# CP-S11-C — Two elementary fixed-cut bounds for the actual IR79a matrix obstruction

S-008 / BN-11, independent source audit and partial simplification. Main pin a8c4c53b60641be7427f438bde2c82a71be6ca76. The exact source is [IR79a §2, condition A1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a8c4c53b60641be7427f438bde2c82a71be6ca76/research/independent/81a-transfer-models.md), with the original [V §§5.1–5.5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2158-L2786). Read the entire indicated source interval. We prove elementary substitutes for **two** steps on every fixed flattening, independent of the December ATG/ACH general comparison. The final rectangle and simultaneous position argument still require a compatible comparison theorem; this is not a proof of A1, a replacement of IR79's finite axiom package, or an unrestricted field-cost estimate.

Use natural logarithms and the normalized local weights n_v=[K_v:Q_{v0}]/[K:Q] over any number field. For a finite array F_v is the entry maximum at finite places and Frobenius norm at archimedean places; each fixed flattening leaves these norms unchanged. For zero in log-positive bounds use log^+0=0. All the ranks below are ordinary ranks over the number field for the **same chosen cut** of the array.

## C1. Local approximation, with no spectral hypothesis

Let Y be nonzero, U a restriction at one site, and suppose at each v of a finite set Sigma of finite places Y is integral and a restriction V_v of U satisfies

$$
 \|Y-V_v\|_v\le e^{-a_v},\qquad a_v>0 .
$$

Write s=rank Y, R=rank U, Lambda=sum_v n_v log^+ F_v(Y), A_Sigma=sum_{v in Sigma} n_v a_v, and u=Lambda/A_Sigma. If u<1, then U is nonzero and

$$
 0\le \log s-\log R\le -\log(1-u).
 \tag{C1}
$$

This sharp-shaped bound is stronger than the entropy-loss expression in V's local approximation lemma for a fixed flattening. It permits arbitrary height of the local restriction maps. No uniformity or limit in the size of the array is required.

Proof. Choose one nonzero s-minor D of the fixed flattening of Y over K. At each v of Sigma, V_v is integral (by integrality of Y and small error), of rank at most R. Expanding D by rows from V_v and Y-V_v, every nonzero term has at least s-R error rows. By the ultrametric inequality, log|D|_v<=-(s-R)a_v. At other finite places use the entry-maximum bound |D|_v<=F_v(Y)^s. At infinity use Hadamard, bounding each row norm of the minor by the Frobenius norm of the array. The product formula on this **single** nonzero minor gives

$$
 (s-R) A_{\Sigma}\le s\Lambda .
$$

Restriction monotonicity of matrix rank gives R<=s. Rearrangement proves C1, including u=0. Different minors at different places cannot be substituted in this proof.

## C2. Placewise choice of a small summand, with no spectral hypothesis

Suppose Y is nonzero and for each place v we choose a decomposition Y=E_v+Z_v over K, with E_v nonzero and from a fixed finite collection of choices. Suppose rank Z_v<=R for every v and

$$
 \sum_v n_v\log F_v(E_v)\le-\sigma h,\qquad
 \max\left(\sum_v n_v\log^+F_v(E_v),
            \sum_v n_v\log^+F_v(Z_v)\right)\le C h ,
 \qquad h>2\log 2/\sigma .
$$

Then R>0 and

$$
 \operatorname{rank}Y
 \le R\,\frac{(2C+\sigma)h}{\sigma h-\log 2}
 \le R\,\frac{2(2C+\sigma)}{\sigma}.
 \tag{C2}
$$

Again, this does not use a local spectral distribution or its comparison axiom. If R>=s it is immediate. Otherwise expand the same fixed nonzero s-minor D of Y at each v by rows. At most R rows from Z_v can occur in a nonzero term. Put c_v=max(0,log F_v(E_v),log F_v(Z_v)), with the last term omitted for zero. Each such determinant term is bounded in absolute value by F_v(E_v)^{s-j} exp(j c_v) for j<=R. This is Hadamard at infinity and ultrametric determinant expansion at finite v. The exponent is increasing in j, since log F_v(E_v)<=c_v. There are at most 2^s row choices at infinity; at finite places their sum has the same maximum bound. It follows that

$$
 \log|D|_v\le(s-R)\log F_v(E_v)+R c_v+
                 {\bf1}_{v\mid\infty}s\log 2 .
$$

Sum with n_v, use the product formula, the sum-one archimedean weights and sum n_v c_v<=2Ch. Thus 0<=-(s-R)sigma h+2CRh+s log 2, which rearranges to C2. The case R=0 is excluded by the strict inequality on h. This proof includes nonintegral entries and any field degree, with the displayed normalization; it does not replace a choice-dependent minor with a different scalar.

## C3. Apply these directly to the actual A1 setup and enlarged stack

Keep all of IR79a A1's parameters, matrix hypotheses, disjoint alternative probes, mask maps, simulation approximations and common/individual discrepancy ranks. In the actual four-site notation of V, let U be the helper stack at M, U' the enlarged stack appending **all** target differences, and C the target W_* tensor S_1. Use the actual word X_m with its sole insertion position tag at M. No generic tensor is substituted for these arrays.

At each place above a simulation prime, U' is approximated by a map at M on U, with a_v>=e^{-410X}h/2. The premise is a simultaneous approximation of the appended blocks, not just individual height data. Total selected weight is >=e^{900X}, since the weights above each of the distinct rational primes sum to one. The joint positive size of the enlarged stack before Euclidean correction is <=4h; after correction <=5h as in A1. In detail the log entry count is at most log N+4n log D+2log r, since both mask sizes are <=D, probe column count <=r, and the tag is counted once. The Frobenius correction is half that log count at infinity. A1 gives log(rD)<=e^{-500X}h, log N<=1000X+log 2, n<=X, h>=exp(20000X). Thus the Frobenius correction is <h; even after multiplication by m_*<=2exp(100X) and inclusion of log m_*/2 it is <zeta h/8, using zeta^{-1}<=R_*<=X. This verifies the actual normalized number-field dimension budget without a real-place exception. In C1, u<=10e^{-490X}, hence

$$
 m_* \big(\log\operatorname{rank}U'
                  -\log\operatorname{rank}U\big)<1
 \tag{C3}
$$

on every fixed cut. For instance -log(1-u)<=2u for u<=1/2. This removes the use of ACH A.1 for V's simulation-prime cost in the fixed-cut version of A1.

Next, at each place use the alternative probe with the smallest local entry maximum in the actual insertion word (same choice at every position). This writes X_m=E_v+Z_v, where Z_v is a restriction at M of (U')^m by selecting the required target-difference block word exactly once and recording its position. The enlarged stack includes each required difference. The tag and the full-rank alternatives make E_v nonzero. Its joint signed logarithmic norm is <=-zeta h/2. Indeed the helpers contribute at most m_*(e^{-200X}+e^{-150X})h<=zeta h/8, target transport <=zeta h/4, local minimum probe <=-zeta h in weighted sum, and the archimedean correction <=zeta h/8. The same positive estimates using 3h for the probe, including differences of alternatives with disjoint supports (or the explicit archimedean correction), give positive sums <=10h on both tensors. This is the actual placewise decomposition of V, now at arbitrary normalized number-field weights, not a simultaneous smallest probe chosen once for all places. The scale assumptions in A1 give h>2log 2/(zeta/2). C2 with sigma=zeta/2, C=10 and R=(rank U')^m, followed by C3, yields

$$
 \log\operatorname{rank}X_m
 \le m\log\operatorname{rank}U+
       1+\log\!\left(\frac{2(20+\zeta/2)}{\zeta/2}\right),
 \quad 1\le m\le m_* .
 \tag{C4}
$$

All these arguments are finite matrix/number-field identities, with universal numerical bounds. They can be used as elementary intermediate statements in a recursively encoded proof-search fragment, not as evidence that the full search or remaining matrix obstruction has been proved. Neither uses the unknown tensor comparison nor a final height inequality.

## C4. Why these two replacements do not yet remove the planar dependency

The source needs a strict position-price surplus for the detected index j shared at A,M,T_0, compared with the test wire shared at A,T_0. For a single fixed cut, the ideal tagged tensor has the factor m in rank if and only if its shared label crosses the cut. The test wire already contributes the same factor if A,T_0 are separated. Therefore a positive rank surplus from this shared position is possible only when A,T_0 are on the same side and M on the other (L can be either side). For clarity this is a statement about the **selector contribution** of the specified construction, not a prohibition on all fixed-cut obstructions.

On the actual horizontal error cut the two sides are {A,L} and {M,T_0}, after moving the packet indices to the endpoints. This is the cut directly controlled by the common and individual discrepancy rank estimates: the source expands E_{ij}+E'_{ij}, obtains a rank factor exp(-beta lambda X/4) relative to (Db)^n, and sums over 3^n patterns. A,T_0 are separated on that cut, so its selector surplus is zero. On the vertical cut (bottom {A,T_0}, top {L,M}) the selector surplus is log m, but only the unsplit packet-span bound N(m_-+m_+)^n is proved in the source; it supplies no exponential saving relative to the ideal vertical rank by itself. With M alone on the opposite side the horizontal-rank bound cannot simply be transported without counting the moved packet indices. In particular b is unbounded at the arbitrarily large certificate primes; a factor b^n is not a constant that can be absorbed in A1's margin. The original source uses **both** ranks on the same error array, with coefficients lambda_h and t, plus the small positive geometric surplus e_gap.

The obstruction to just adding cut prices is algebraic, not a matter of constants. Let two cuts of a rectangle be its horizontal and vertical rank partitions. A wire along the horizontal edge has rank R on the first cut and one on the second, and a wire along the vertical edge has ranks one and R. Give them trivial factors elsewhere, and take their direct sum with separate blocks at every site. Both cut ranks of that sum are R+1. With positive cut coefficients a,b, the sum of weighted log ranks has value (a+b)log(R+1), but the individual values are a log R and b log R. The difference from their maximum grows at least min(a,b)log R. Thus no fixed logarithmic overhead for an ordinary sum of two tensors is valid for this weighted cut functional. This remains a counterexample after padding the two summands as arrays in one format. The final comparison of Y with Y_* and its grouped error in V 2700–2786 uses precisely such a common sum rule, not separate flattening ranks. Merely having C3–C4 on every cut does not supply it.

On the particular line placement obtained by setting t=0 in V the shared-label surplus e_gap vanishes. No proof is given here for a different line construction, a different decoder, or a more restrictive actual packet family with a vertical rank saving. A promising concrete next question is whether the *actual* packet-section spans and common quotient of the W/IR53 decoder give a new bound on the same error flattening with A,T_0 together, including all helper tags, without a growing packet factor. If that cannot be done one must retain a genuine planar comparison functional (and complete the modular/adelic proof audit). C1–C4 substantially simplify the first two steps but do not solve the full IR79a numerical exclusion. The external proof and IR79a proof-search hypothesis remain conditional on their remaining exact intermediate inputs.

See [CP-S11 checkpoint](../../checkpoints/CP-S11-native-monic-and-fixed-cut-audit.md) for the combined handoff, provenance, verification limits and actual current dependencies.
