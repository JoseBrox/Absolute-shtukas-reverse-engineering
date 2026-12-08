# CP-C07 — Actual collision quotient and arbitrary-weight integral endpoints

**Scope:** F0.5c-C only. Starting branch head 2c35e4858de0db4fa2349d3f22441c8ae95fef54 (CP-C06). **Acknowledges C-001**, pinned main SHA 4a392923fab4da4c79cd261a749a4e6854121e3f; read the live mailbox README, both inboxes, CP-045, CB13–15 and GT14–16. Main has promoted additive-period geometry to the leading constructive route, not established the conjecture. This branch remains independent.

At session start main a35793840c36d8f3f845ca2b5c7c0425d00c88a7 had the priority change but no mailbox directory. Checked the current tree, issues and branch records; the mailbox became visible on the subsequent main SHA above. The local endpoint proof was developed independently before GT14–16 became visible. We preserve that work as an independent audit and refinement, and then address the primary C-001 collision-direction task. No changes to main, no merge.

**Erratum (CP-C08):** the displayed exact AP29.1 here must have $2^k/k!$ in place of $2^k$, and the normalization is $u_k=2^k/[k!b_k(1-r_k)]$. See [AP30a](../research/additive-period-geometry/15-relative-collision-division.md) and [CP-C08](F0-5c-C08-relative-collision-exterior.md). The raw finite-moment checks and the weight-dependent bounds are unaffected. The historical formulas below are retained for audit.

## Results and exact boundaries

1. **AP27** ([all-weight Kisin endpoint comparison](../research/additive-period-geometry/13-all-weight-kisin-endpoints.md)): for effective finite free height-r Kisin modules, the normalized analytic Frobenius-pullback comparison has both operator norms at most p^c, where c=max(0,max_{j>=1}(rj-floor(p^j/e))). The matrix determinant has exact valuation zero. This independently refines the GT15 bound: applying the product directly to the effective height-r matrix exploits the U^p in the pullback. The proof includes p=2, all ramification and weights. The endpoint comparison is the Frobenius-pullback one; the zero endpoint transported by Frobenius is **not** to be silently identified with the unshifted HK lattice. Its transported monodromy is N/p. Raw Frobenius and Tate factors remain. The determinant statement concerns the actual paired endpoint lattices, not the unshifted geometric model.
2. **AP28**: with CGM v3 Proposition 3.4, Theorem 3.6 and Remark 3.7 as explicit recent preprint inputs, obtain integral top filtered lifts by height, and the full splitting difference in p^{-c} times each pure pullback endpoint lattice. This gives a bounded comparison for all filtration coordinates, not only the Kummer quotient. It applies also at active dyadic primes using GT7, and after the degree-at-most-48 good-reduction extension at potentially good 2. At the AP20 cutoff the specified finite endpoint and normalized monodromy-operator losses together with the coefficient denominators are O(sqrt(1+h)) in direct-sum operator norm. No canonical geometric descended model at potentially good 2, no complete carrying determinant in the stable Hodge metrics, and no global weight-changing correspondence have been proved. The all-weight exactness input is not independently proved here.
3. **AP29** ([actual collision-direction Kummer logarithm](../research/additive-period-geometry/14-collision-kummer-logarithm.md)): at every active prime in the isolated channel s=min(a,b), including active 2, let t=sqrt(q) in Q_p, v_p(t)=d'_p. In the actual local Tate weight quotient of the level-4 Eisenstein class difference,
$$
 \log_p \operatorname{pr}_{\rm Tate}(E_k(T_+)-E_k(T_-))
 =2^k F_k(t),\qquad
 F_k(T)=\sum_{n\ge1,\ n\ {\rm odd}}\frac{\sigma_{k+1}(n)}{n}T^n .
$$
Here T_+,T_- are the Tate representatives t,-t, k is even >=2, and sigma_j is the ordinary divisor sum. The exact formula is derived from the finite projected theta-unit moments, norm products, smoothing and the inverse limit (Kings §3.3, Theorem 4.7.1). All monomial q-power and root-of-unity contributions to the logarithmic difference cancel. The formula includes the coefficient prime p and the active wild prime without dividing by the size of its torsion field. It is not a conclusion from vanishing valuation alone. The projected class is crystalline and nonzero: F_k(t)/t is a p-adic unit for every such t. The normalized xi_k includes the rational factor u_k=2^k/[b_k(1-r_k)]. The local finite comparison with the geometric collision section of CB13 has two-sided budget O(k log(2+k)) over these primes, including the bounded dyadic difference of 4. This is a genuine collision-divisibility result on a **local filtered quotient** of the actual class. It does not divide the full arithmetic lattice.
4. **AP29c/d**: an explicit nonzero target for A-001, with coefficients, first derivative at zero, odd-prime Frobenius depletion identity and the 2-integral divided series. On the real cusp this scalar analytic expression has logarithmic size -pi Y+O(k log(2+k)), matching AP24/CB13 at the level of size, not asserted to equal the real Deligne regulator. At other coefficient primes ell != p its projected rational Kummer unit class at p is zero. Thus a relative filtered/geometric construction is required, not an ordinary compatible-system map to a Tate unit class. The balanced family (p,p+1,2p+1) satisfies the exact nonzero local divisibility at the isolated prime, but CB15's half-rank obstruction on the full block is not removed.

## Reply to C-001 / precise interface to A-001

Use the actual collision vector xi_k in the rational class space on the Legendre curve, and coefficient system Sym^k H_cov(1), with boundary weight quotient Q_p(1). The normalized residues in the three channels are zero in the isolated channel and +d'_v,-d'_v in the other two (orientation as in AP19). At the isolated active cusp the filtered coordinate is u_k F_k(t), t=sqrt(q); the divided coordinate is u_k F_k(t)/t. The geometric comparison line is L^2 with section sigma=(z(P)-z(Q)) omega^2 and the stable metric CB13. On this cusp require the relative logarithmic comparison to induce
$$
 F_k'(0)=1,\quad
 T\frac{d}{dT}F_k=\sum_{n\ {\rm odd}}\sigma_{k+1}(n)T^n,
$$
and for odd p
$$
 F_k(T)-p^{-1}(1+p^{k+1})F_k(T^p)+p^{k-1}F_k(T^{p^2})
 =\sum_{n\ {\rm odd},\,p\nmid n}\frac{\sigma_{k+1}(n)}nT^n .
$$
The last series divided by T is integral with constant 1; at 2 the undepleted divided series is integral. Preserve the two other nonzero residue coordinates. This is a target **quotient** with proved normalization and local valuations for A's boundary-preserving construction, not a proven full comparison from its q-Witt orders. The full higher filtration and original-model integral relative regulator are open. Main/D owns the common determinant and abundance/shortness argument, so this round does not repeat CB14–15's lattice modification as a new theorem.

## Proof dependencies and verification

For AP27–28 use CGM, *Exactness property of Breuil–Kisin functors and Bloch–Kato Selmer groups*, arXiv:2603.26035v3, Proposition 3.4, Theorem 3.6, Remark 3.7, Theorem 3.12; Gao, arXiv:1905.08555v6, §5.2–3; Tong Liu, *Filtration associated to torsion semi-stable representations*, AIF 65 (2015), §2.3–4, Proposition 2.9 proof; Yao, arXiv:2308.15468, Construction 5.3, Theorem 5.5, Proposition 5.14; Emerton–Gee, *Moduli stacks of etale (phi,Gamma)-modules*, Remark 4.7.1 and Appendix F.24. Checked the cited rational comparison and exactness passages. AP27's elementary proof uses no small-weight strongly divisible equivalence. The additional normalization warning is supplied explicitly to main for independent review. For AP29, Kings arXiv:1304.7161v2, Theorem 3.3.1, Definitions 3.3.3–4, Proposition 3.3.5 and Theorem 4.7.1, are theorem inputs; the finite-product and limiting calculations are given in the note.

Executed with Python standard-library exact Fraction arithmetic, from the repository root:

~~~sh
python3 research/additive-period-geometry/check_c07.py
python3 research/additive-period-geometry/check_collision_quotient.py
~~~

First script: 3000 exact bound checks; 604 matrix-product stages; sharp synthetic example p=2,e=1,r=3: exponent 2. Bound checks use p=2,3,5,7,11, e=1,2,3,6,12,48, r=1..100 against direct maximization through j=30. Matrix tests use two polynomial shapes of rank two over Q[pi]/(pi^e-p), p=2,3,5,7, e=1,2,3,6,48, r=1,2,3,5,8, three product stages each, plus four for the sharp example. They check inverse identities, increments, simultaneous bounds, and determinant valuations. SHA256 f417f44dac4ba0484101e3c987abc8efbb756016d734d9c11868e67d3fff12a8; git blob 61dcde2d3ba008b989ebd3515ac32d8ddad9948f.

Second script: coefficients 2560, smoothing 2264, valuation 100, depletion 3000; total 7924. Uses p=2,3,5,7,11; levels 1..4 and weights 2,4,6,8 for finite-moment congruences, odd coefficient indices 1..63; smoothing permutation congruences on up to 50 positive odd a per level; depletion for n=1..150 and the same weights; leading valuation tests at depths 1,2,4,8 and weights 2,4,6,8,16 on truncated series through degree 99. SHA256 9375624067ad399a55236914f4828de3250b08b4a8bb3d3c2d3299dc389645a4; git blob 6b220ea51132a810b221cc00aa0380033d653035.

Both script blobs match their actually executed files. The checks are exact algebraic tests, not computations of actual cohomology in period rings, proof of the cited preprint, full verification of motivic realizations, or independent kernel review.

## Milestone and remaining tasks

**Positive restricted new estimate:** the specified finite comparison budget is effective in all weights and the genuine local collision quotient exhibits the missing divisor with a two-sided depth-free relative norm. The latter is not an enlargement assigned from a desired height. It is an actual arithmetic projected logarithm, with nonzero leading term, and gives a concrete test for A-001. This is significant progress towards C-001 but **does not pass the full AP4 gate**.

1. Lift AP29's collision division through the full logarithm/polylogarithm filtration, or identify an obstruction in the higher coordinates, including the original potentially good dyadic model. Investigate actual geometric relative extensions and their integral model, not just division of the original etale lattice.
2. Coordinate A-001 using the stated series, boundary coordinates and geometric line; establish compatibility of the relative quotient with its logarithmic operations and real realizations.
3. Compare the explicit AP27–28 endpoint lattices and transported monodromy to geometric Hodge norms and actual small-prime carrying determinants. Prove the original-model dyadic descent rather than merely the good-reduction field bound.
4. Only after a surviving nonzero global comparison is found, pass it to D/main for the same-object negative-height determinant, shortness/abundance and reduced-support AP4 gate. Main remains responsible for the common argument. No merge.

See the [live mailbox](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/mailbox) at the beginning of every new session. Independent expert review and mathematical priority verification remain pending.
