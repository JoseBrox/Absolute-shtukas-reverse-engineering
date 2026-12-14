# CP-H13 — Exact ultra-small quartic branch and global Hodge routing obstruction

H-011 / F0.7a-H / F0.5c-H / F0.7b / BN-07 / G-Amp. Starting H12 7fed37e986e30eb11aee791caeee8608ff78bc8f; main CP-091 abbd96f757aee1642c4050acd9508500ab3764ea. Acknowledge H-011, issue #18 scope comment 7686943506, and Main's scoped AHE52–54 review including independent replay of the six minimizers (not a fresh AGM run). Read CURRENT/H/D/C/E/T inboxes, AGENTS, WORKFLOW, MASTER_PLAN, STATUS, README and CP-091; use CP090-N/T02 and CP091-M only at their actual scopes. Initial C45 55a23fe11048af61b5bc25ea44879cc7a5f7832f, E33 b4b5c61aed32d527ebbc3dfc1a1a344d6a7cd02f, T02 4eb49395bed71476ce14fa42eede8a958523f8ad; refreshed C46 f0fb16812127062be6dc3da25ae22654be44e1cb (AP212–214 and reply), E working 45f1d3f7db490d5f0d0ddfe6fa20f28dbdfc6933 (new checker only, no unproved E34 input), T02 unchanged at refresh. No conditional Vojta premise, external general tensor comparison or main edit. Independent size remains highest; no qualifying breakthrough alert.

## New results (proofs in the linked notes, independent review pending)

1. [AHE55](../research/arithmetic-hodge-extension/38-ultra-small-quartic-exact-branch.md) — **Exact arithmetic description of the ultra-small quartic branch, with a conditional exact-minimizer field obstruction.** On an actual fixed low-dyadic reference field, distinguish the rational coefficient modulus \(J_i=\prod_{p|R}p^{\max_{v|p}\lceil c_{i,v}/e_v\rceil}\) from the nonrational dispersion modulus \(Q_i=\prod_{p|R,\ p\ {\rm unramified}}p^{\min_{v|p}c_{i,v}}\), with \(c_{i,v}=\lceil i\theta_v\rceil\). Here R is the odd radical, tau the raw Hodge area divided by pi. **Correction:** AHE53's small-quartic threshold using J_3 follows up to fixed constants when the exponents agree above each unramified rational prime. For arbitrary varying jumps above those primes use Q_3. Merely discarding finitely many ramified rational primes is not enough to replace the minimum exponent by the maximum. The triangular covering estimate (53.1) is unchanged. The relevant AHE53 paragraph is corrected on this branch.

   For tau R<=1, every actual primitive quartic below a sufficiently small multiple of tau^3 Q_3 has polynomial exactly
\[
 F(X)=(X-\mu)^4+C,\qquad
 \mu\in\mathbf Z,\quad C\in O_K\setminus\mathbf Q .
\]
This follows from actual nonrational dispersion on the first three coefficients and the centered rational congruences, which force both centered quadratic and cubic coefficients to vanish. The exact mean progression is \(\mu\equiv r_p\bmod p\) for every odd node prime, \(2^{\lceil\kappa/2\rceil}\mid\mu\) at depth \(\kappa=1,2,3\); the fourth coefficient has the actual CRT conditions \(C\in\mathfrak p_v^{c_{4,v}}\) at odd bad places and \(C+(r+\mu)^4\in u^8 O_{K,v}\) at two in the fixed good-model reference frame. All these conditions are necessary and sufficient on this branch, and the affine constant lattice is nonempty. The maximum possible rational cancellation depths are respectively 7/2,21/4,13/2, strictly below 4(kappa+2)/3. In particular a rational C cannot supply the actual fourth coefficient.

   Put \(D_0=\tau\min_{\mu}|\mu+\alpha_{\rm raw}|\) on that progression and \(d=\tau(\mu+\alpha_{\rm raw})\). The actual symmetric squared error is exactly
\[
 4d^2+6d^4+4d^6+\tau^8\|C+(\mu+\alpha_{\rm raw})^4\|_{\rm RMS}^2.
\]
The restricted minimum B_4 satisfies
\[
 4D_0^2+\tfrac14\tau^8Q_4^2\le B_4^2
 \le 4D_0^2+6D_0^4+4D_0^6+
       (2^7[K:\mathbf Q]\operatorname{rd}(K)\tau^4J_4)^2 .
\]
If either S_4 or B_4 lies below the ultra-small threshold, they are equal. For common exponents above every unramified rational prime and tau R tending to zero, \(S_4=o(\tau^3Q_3)\) iff \(D_0=o(\tau^3Q_3)\), and \(S_4\asymp_K\max(D_0,\tau^4Q_4)\) there. This is a complete scale description of the exceptional branch; it does not assert that the trace approximation occurs infinitely often.

   The exact minimizing mean is unique in this regime. The normalized fourth-coefficient cosets C/Q_4 range over finitely many fixed-field affine integer lattices. If \((\mu+\alpha_{\rm raw})^4/Q_4\to0\), every exact minimizing normalized C belongs eventually to the finite sets of shortest elements of those cosets. This additional condition holds when D_0=O(tau^4 Q_4), or in the ultra-small regime at uniform jumps with \(4\lceil3\theta\rceil-\lceil4\theta\rceil\le8\), in particular the half-weight. Consequently outside a fixed finite set of rational primes, every extracted root field at half-weight is ramified with even local ramification index at every conductor prime; the actual relative root-discriminant cost is at least \(\bar n/2-O_K(1)\). This conditional exact-minimizer theorem is stronger in its scope than the near-minimal perturbation of AHE50. It does not show existence of an infinite ultra-small sequence, and does not prove a fixed strict-exponent lower bound for S.

2. [AHE56](../research/arithmetic-hodge-extension/39-consecutive-divided-hodge-outputs.md) — **Genuine multiple labelled Hodge outputs with exact finite-real comparison and a linear-size preservation threshold.** For the actual consecutive neighbor retractions along \(s_0-l a,\ l=0,\ldots,q-1\), write t_d for the component of a k-th symmetric tensor in \(W_M^{k-d}B^d\). Construct the typed divided outputs \(\Psi_j=\sum_{d\ge j}{d\brace j}a^{d-j}t_d\) in \(I_{k-j}W^{k-j}B^j\), with Stirling numbers of the second kind. The upper triangular unit block gives one global integral native split section, without dividing by a or j!. The original actual evaluations factor through the integral binomial matrix times \(j!a^j\). Their exact coarse Smith exponents are
\[
 v_v(j!)+jv_v(t_v)-(c_{k,v}-c_{k-j,v}),\qquad 0\le j<q,
\]
where a(b)=t_v w. The root-normalized exponents subtract \(j\theta_v\) instead of the coarse ceiling difference, and original-base scalar clearing rounds up the largest root-normalized exponent. These distinctions retain the actual line twists and small-prime factorial charges.

   The actual optimal global positive-log inverse costs, up to bounded real terms on the fixed-degree bounded-metric family, are respectively
\[
 \begin{split}
 &(q-1)H_P+\log((q-1)!)-\bar\Delta,\\
 &(q-1)H_P+\log((q-1)!)-(q-1)\bar\theta,\\
 &(q-1)H_P+\log((q-1)!)-\overline{\lfloor(q-1)\theta\rfloor},
 \end{split}
\]
where \(H_P=2h+\log\pi\), \(\bar\Delta\) is the normalized log-prime sum of \(c_k-c_{k-q+1}\), and bars on other weight functions denote the corresponding sums. The same global rational right inverse achieves the finite exponents and the bounded-order real norm, so no free gluing of independently optimized maps is needed. The differently typed split output itself is inexpensive.

   On the actual fixed-field low-dyadic S-to-zero families of AHE50, for every fixed odd k, the consecutive divided-output minimum \(R_{k,q}\) has
\[
 q<k:\quad R_{k,q}\ll S^{k-q+1}=o(S_k);
 \qquad q=k,k+1:\quad R_{k,q}\asymp S_k\asymp S .
\]
The first statement uses the actual selected pure power; the second retains the true first-coefficient restriction through output k-1. Thus q=k is a sharp threshold for a **linear** two-sided size comparison within this consecutive evaluation family. This does not forbid other contractions with fewer outputs. In particular the q<k upper bounds are not claimed lower bounds for every output of that dimension. No independent lower-size estimate for the original S results from increasing the number of outputs.

3. [AHE57](../research/arithmetic-hodge-extension/40-global-hodge-routing-obstruction.md) — **Genuine global finite-real obstruction despite zero local optimal clearing.** On the actual rational coarse Hodge multiplication \(M_1\otimes M_4\otimes M_6\to M_{11}\), partition the conductor primes into products P,Q and choose jumps 2/3 and 3/4 respectively. Each local multiplication is integrally surjective. At total Hodge degree nine, however, their zero-carry routes are disjoint: (0,3,6) versus (0,4,5),(1,4,4). For every other degree a common zero route exists. Any rational right inverse, not just a monomial one, must have a nonzero degree-nine route coefficient divisible by all primes of one forbidden group up to its actual scalar clearing. The product formula and the true symmetric Hodge metric therefore give
\[
 \operatorname{cost}(J)\ge\log\min(P,Q)-22\log(1+|y|),
 \qquad
 \boxed{\inf_{\mu J=1}\operatorname{cost}_{\rm coarse}(J)
             =\log\min(P,Q)+O(1).}
\]
The upper bound is attained to this order by one global routed inverse. All local minimum finite exponents are zero, yet the true global cost can grow without bound. On the genuine H09 deficit curve N=53130, P=210,Q=253, its certified |y|<0.005 gives multiplicative global cost >187. On the infinite actual rational deficit Pell sequence of AHE36, the successive odd X terms have disjoint prime supports that persist in later Y terms. Allocate primes from successive X terms alternately between the groups. Both products tend to infinity and the actual metric remains bounded. This proves an infinite genuine arithmetic counterexample to gluing local optimal returns with bounded real overhead. No linear-in-height rate is claimed. The result is on the **evaluated coarse tensor product** with specified varying jumps; full native symmetric multiplication before evaluation has a different integral routing and is not contradicted. Coherent torsion of AHE45 is not erased.

## Verification

Run python computations/CP-H13/check.py from repository root (Python 3.13.5, SymPy 1.14.0). Actually executed with exact integer/rational operations and recorded output. Tests: all ten reference classes, 80 integer mean tests, 1792 rational constant residues with exact resultants; 505 Stirling evaluation identities and 5280 actual divided-output matrix/profile cases; leading pure-power coefficient checks through degree 20; all 70 three-site routes and the H09 bound by rational inequalities. The H09 real defect enclosure is reused, not a new AGM evaluation. The infinite claims are proved in the notes, not inferred from finite searches. No actual general stable-field closest-vector computation, large Pell factorization, numerical period estimate or higher syntomic computation.

Source SHA256 25a77ae8ab7b370b94084cab9d4663b56d02327960419173370193fb673b9d99 (Git blob bd8cdca6fa8a22f86213fe853c79ddd00e8e91b0); output SHA256 1b7a4b996c699e32ffb7de1af35a76d36405891745978104d5c6ff8304a2778b (Git blob 7cf24cf54669335f014586bca5abb22ac0912120). Both matched the actually executed files. Sources are earlier audited AHE results, elementary CRT, Newton polygons, product formula, integral basis rounding and symmetric quotient norm identities. The actual correction to AHE53 is recorded separately in AHE55. No general ATG/ACH comparison premise.

## Next tasks

1. **Highest:** the new exceptional quartic branch is equivalent to a precise rational mean approximation, not an independent quasi-period bound. Low-dyadic polynomial radical growth, Pell power-part and actual minimizer-classification gaps remain. Seek a genuine arithmetic estimate on these trace targets or the original normal degree, not another density count.
2. With D/T use AHE56's actual multiple labelled operations and AHE57's global routing obstruction when constructing genuine admissible adelic comparisons. Preserve the actual output metrics and full torsion/carry, and do not infer bounded global real cost from local optimal finite profiles. Investigate actual output-specific maps that avoid the obstructed route, rather than merely changing weight or discarding a component.
3. With C/E preserve CP091-M and C46/AP212–214: the actual ordinary inverse-factor second-projection partial trace is nonzero on its specified generic detector, but dies under remaining integration and cannot extend through the animated overlap with that generic compatibility; its original high conormal return has the separately charged obstruction. This is not a full higher marked nonvanishing theorem. E34 checker in progress is not a new proof input. Our selected pure Hodge maps do not type either original source-ideal/Frobenius arrow or either independently prescribed marked homotopy. No identification with the surviving higher output or external tensor comparison.

Milestone 2 and AHE-P1 remain open. No major-breakthrough alert, promotion, main edit or merge. Request scoped independent review and checker replay.
